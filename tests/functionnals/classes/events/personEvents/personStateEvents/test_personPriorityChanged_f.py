"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personPriorityChanged import *
from tests.commons.commonTargetEventTests_f import *

class Test_personPriorityChanged_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonPriorityChanged

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonPriorityChanged
    target = PersonTarget()
