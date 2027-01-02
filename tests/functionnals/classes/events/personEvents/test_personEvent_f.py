"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_personEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonEvent
    target = PersonTarget()
