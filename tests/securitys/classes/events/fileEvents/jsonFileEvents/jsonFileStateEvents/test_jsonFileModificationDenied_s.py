"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_jsonFileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the JsonFileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = JsonFileModificationDenied
    target = JsonFileTarget()
