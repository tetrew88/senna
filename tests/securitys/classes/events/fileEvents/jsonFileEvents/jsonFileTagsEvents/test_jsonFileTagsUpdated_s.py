"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileTagsEvents.jsonFileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileTagsUpdated
    target = JsonFileTarget()
