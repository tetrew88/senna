"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTagRemoved
    target = ProcessTarget()
