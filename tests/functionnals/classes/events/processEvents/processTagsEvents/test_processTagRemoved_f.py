"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_processTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessTagRemoved
    target = ProcessTarget()
