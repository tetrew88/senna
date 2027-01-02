"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonActivated
    target = PersonTarget()
