"""extra import"""
import unittest

"""core imports"""
from classes.events.personEvents.personStateEvents.personModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_personModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the PersonModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = PersonModificationDenied
    target = PersonTarget()
