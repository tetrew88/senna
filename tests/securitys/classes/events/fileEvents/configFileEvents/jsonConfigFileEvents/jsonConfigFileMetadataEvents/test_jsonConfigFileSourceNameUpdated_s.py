"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonConfigFileSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonConfigFileSourceNameUpdated
    target = JsonConfigFileTarget()
