"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileStateEvents.jsonFileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileModificationDenied
    target = JsonFileTarget()
