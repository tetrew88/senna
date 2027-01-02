"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personLifeCycleEvents.personCloned import *
from tests.commons.commonTargetEventTests_f import *

class Test_personCloned_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonCloned

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonCloned
    target = PersonTarget()
