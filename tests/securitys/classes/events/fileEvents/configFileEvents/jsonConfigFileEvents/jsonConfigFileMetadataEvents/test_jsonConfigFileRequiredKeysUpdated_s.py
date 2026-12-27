"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileRequiredKeysUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileRequiredKeysUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileRequiredKeysUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileRequiredKeysUpdated
    target = JsonConfigFileTarget()
