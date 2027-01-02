"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_personEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonEvent
    target = PersonTarget()
