"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFilePathUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFilePathUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFilePathUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFilePathUpdated
    target = JsonConfigFileTarget()
