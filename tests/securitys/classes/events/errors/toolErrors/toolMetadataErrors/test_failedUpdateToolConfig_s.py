"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.toolMetadataErrors.failedUpdateToolConfig import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateToolConfig_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateToolConfig

            heritage:
                CommonTargetEventTests_s

            test scenarios (in addition to the inherited tests):
                config values never exposed
    """

    eventClass = FailedUpdateToolConfig
    target = ToolTarget()

    def test_security_config_values_never_exposed(self):
        targetInstance = Tool(id=77, readOnly=False, toolConfig={"apiKey": "super-secret-value"})
        err = FailedUpdateToolConfig(modifiedKeys=list(targetInstance.toolConfig.keys()), readOnly=False)
        assert err.set_target_from_instance(targetInstance) == True
        assert "apiKey" in err.modifiedKeys

        for exported in (str(err), repr(err), err.to_json(), str(err.to_dict()), err.to_bytes().decode(BYTES_ENCODING)):
            assert "super-secret-value" not in exported
