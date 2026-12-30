"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileModificationDenied import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileModificationDenied_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileModificationDenied

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileModificationDenied
    target = DomicileTarget()