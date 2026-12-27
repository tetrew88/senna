"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileIdentityUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileIdentityUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileIdentityUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileIdentityUpdated
    target = JsonConfigFileTarget()
