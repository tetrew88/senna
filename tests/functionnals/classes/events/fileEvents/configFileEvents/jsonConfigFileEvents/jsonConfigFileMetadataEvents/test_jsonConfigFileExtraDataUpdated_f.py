"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileExtraDataUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileExtraDataUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileExtraDataUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileExtraDataUpdated
    target = JsonConfigFileTarget()
