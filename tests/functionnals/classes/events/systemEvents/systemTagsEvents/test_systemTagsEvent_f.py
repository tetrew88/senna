"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemTagsEvents.systemTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemTagsEvent
    target = SystemTarget()
