"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessActivated
    target = PersonAccessTarget()
