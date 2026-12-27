"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_processTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessTagAdded
    target = ProcessTarget()
