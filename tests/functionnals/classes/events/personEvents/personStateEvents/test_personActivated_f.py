"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonActivated
    target = PersonTarget()
