"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personPriorityChanged import *
from tests.commons.commonTargetEventTests_s import *

class Test_personPriorityChanged_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonPriorityChanged

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonPriorityChanged
    target = PersonTarget()
