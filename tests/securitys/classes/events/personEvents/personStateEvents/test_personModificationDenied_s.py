"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_personModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the PersonModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = PersonModificationDenied
    target = PersonTarget()
