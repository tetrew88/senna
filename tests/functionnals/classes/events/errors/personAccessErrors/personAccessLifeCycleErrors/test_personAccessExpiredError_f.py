"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.personAccessErrors.personAccessLifeCycleErrors.personAccessExpiredError import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessExpiredError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessExpiredError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessExpiredError
    target = PersonAccessTarget()
