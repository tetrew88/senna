"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personExpired import *
from tests.commons.commonTargetEventTests_s import *

class Test_personExpired_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonExpired

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonExpired
    target = PersonTarget()
