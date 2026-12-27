"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFilePathUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFilePathUpdated
    target = JsonConfigFileTarget()
