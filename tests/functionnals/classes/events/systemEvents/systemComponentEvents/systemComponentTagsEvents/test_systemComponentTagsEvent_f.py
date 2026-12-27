"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentTagsEvents.systemComponentTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemComponentTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemComponentTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemComponentTagsEvent
    target = SystemComponentTarget()
