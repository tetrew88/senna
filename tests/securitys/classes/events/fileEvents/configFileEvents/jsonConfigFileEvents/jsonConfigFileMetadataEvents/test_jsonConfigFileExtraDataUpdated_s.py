"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileExtraDataUpdated
    target = JsonConfigFileTarget()
