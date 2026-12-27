"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileDescriptionUpdated
    target = JsonConfigFileTarget()
