#!/usr/bin/env python3
from pathlib import Path

path = Path("experimental/libbox/config.go")
source = path.read_text(encoding="utf-8")

include_line = '\t"github.com/sagernet/sing-box/include"\n'
if source.count(include_line) != 1:
    raise SystemExit("Expected exactly one sing-box include import; source changed")

source = source.replace(
    include_line,
    include_line + '\tturnrelaybox "github.com/romanrublev/turnrelay/singbox"\n',
    1,
)

old_registry = (
    "return box.Context(ctx, include.InboundRegistry(), include.OutboundRegistry(), "
    "include.EndpointRegistry(), dnsRegistry, include.ServiceRegistry(), "
    "include.CertificateProviderRegistry())"
)
if source.count(old_registry) != 1:
    raise SystemExit("Expected exactly one default outbound registry; source changed")

new_registry = (
    "outboundRegistry := include.OutboundRegistry()\n"
    "\tturnrelaybox.RegisterOutbound(outboundRegistry)\n"
    "\treturn box.Context(ctx, include.InboundRegistry(), outboundRegistry, "
    "include.EndpointRegistry(), dnsRegistry, include.ServiceRegistry(), "
    "include.CertificateProviderRegistry())"
)
source = source.replace(old_registry, new_registry, 1)
path.write_text(source, encoding="utf-8")
print("Registered native TurnRelay outbound in Libbox")
