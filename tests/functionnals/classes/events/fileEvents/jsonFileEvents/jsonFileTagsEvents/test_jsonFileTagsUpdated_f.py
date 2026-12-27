"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileTagsUpdated
    target = JsonFileTarget()
