"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personStateEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personStateEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonStateEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonStateEvent
    target = PersonTarget()
