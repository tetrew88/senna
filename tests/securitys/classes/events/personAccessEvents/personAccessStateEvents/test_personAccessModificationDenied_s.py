"""extra import"""
import unittest

"""core imports"""
from classes.events.personAccessEvents.personAccessStateEvents.personAccessModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personAccessModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonAccessModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonAccessModificationDenied
    target = PersonAccessTarget()
