"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagAdded import *
from tests.commons.commonTargetEventTests_s import *

class Test_processTagAdded_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessTagAdded

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessTagAdded
    target = ProcessTarget()
