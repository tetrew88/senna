"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personCloned import *
from tests.commons.commonTargetEventTests_s import *

class Test_personCloned_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonCloned

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonCloned
    target = PersonTarget()
