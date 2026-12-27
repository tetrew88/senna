"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemModificationDenied
    target = SystemTarget()
