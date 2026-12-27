"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileTagsEvents.jsonConfigFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileTagsUpdated
    target = JsonConfigFileTarget()
