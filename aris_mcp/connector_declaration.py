"""What ARIS provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
    DashboardCard,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Browse the process models in an ARIS repository, read and export them as AML, "
        "and load them into the knowledge graph."
    ),
    asks=(
        "List the process models in the repository and show me the objects on the order-to-cash model.",
        "Export the purchase approval model as AML and convert it to a workflow.",
        "Add a description attribute to this model, and ingest the whole inventory into the knowledge graph.",
    ),
    example=ProfileExample(
        tool="aris_get_source_status",
        arguments={},
        text="Reports whether the repository comes from a live tenant, a folder of AML files or the bundled sample; nothing changes.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Source",
            can_do="Report where the ARIS repository comes from.",
            tools=("aris_get_source_status",),
        ),
        ProfilePurpose(
            purpose="Browse models",
            can_do="List models, read one model and its attributes, and list its objects and connections.",
            tools=("aris_list_models", "aris_get_model", "aris_get_model_attributes", "aris_list_model_*"),
        ),
        ProfilePurpose(
            purpose="Write attributes",
            can_do="Change attributes on a model or an object of a live tenant, only when writes are enabled.",
            tools=("aris_set_*",),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Load the model inventory, one model with its objects, or a raw model export into the knowledge graph.",
            tools=("aris_ingest_*",),
        ),
        ProfilePurpose(
            purpose="AML import and export",
            can_do="Read an AML export into records, or export one model as AML text.",
            tools=("aris_import_aml", "aris_export_aml"),
        ),
        ProfilePurpose(
            purpose="Canonical workflow",
            can_do="Convert an EPC model to a canonical workflow, or a workflow back to EPC records and AML.",
            tools=("aris_export_canonical_workflow", "aris_import_canonical_workflow"),
        ),
    ),
    settings=(
        ProfileSetting(
            name="ARIS_API_BASE",
            required=False,
            meaning="Base URL of your ARIS tenant for live use; without it the connector reads AML files or the bundled sample.",
            example="https://example.com/aris",
        ),
        ProfileSetting(
            name="ARIS_REPOSITORY_DIR",
            required=False,
            meaning="A folder of AML exports to serve, or the word fixture for the bundled sample repository.",
            example="/data/aml-exports",
        ),
        ProfileSetting(
            name="ARIS_TENANT",
            required=False,
            meaning="Tenant name on a live ARIS server.",
        ),
        ProfileSetting(
            name="ARIS_CLIENT_ID",
            required=False,
            meaning="OAuth client id for a live tenant.",
        ),
        ProfileSetting(
            name="ARIS_CLIENT_SECRET",
            required=False,
            meaning="OAuth client secret for a live tenant.",
        ),
        ProfileSetting(
            name="ARIS_ENABLE_WRITE",
            required=False,
            meaning="Set to true to allow attribute writes on a live tenant; off by default.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="ARIS",
    profile=PROFILE,
    dashboard=DashboardCard(widget_type="aris", name="ARIS", category="Business", icon="workflow", env_prefix="ARIS"),
)
