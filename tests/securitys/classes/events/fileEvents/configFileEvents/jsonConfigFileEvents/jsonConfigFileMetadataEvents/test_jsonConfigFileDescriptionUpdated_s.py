"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileDescriptionUpdated
    target = JsonConfigFileTarget()
