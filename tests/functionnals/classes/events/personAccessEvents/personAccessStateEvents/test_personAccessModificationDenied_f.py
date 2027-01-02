"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personAccessModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonAccessModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonAccessModificationDenied
    target = PersonAccessTarget()
