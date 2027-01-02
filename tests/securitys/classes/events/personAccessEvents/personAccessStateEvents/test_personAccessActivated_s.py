"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessActivated
    target = PersonAccessTarget()
