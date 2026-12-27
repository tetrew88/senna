"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.processTagsEvents.processTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_processTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ProcessTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ProcessTagsEvent
    target = ProcessTarget()
