"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personExpired import *
from tests.commons.commonTargetEventTests_f import *

class Test_personExpired_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonExpired

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonExpired
    target = PersonTarget()
