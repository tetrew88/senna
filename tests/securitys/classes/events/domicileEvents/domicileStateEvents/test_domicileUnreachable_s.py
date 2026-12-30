"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileUnreachable import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileUnreachable_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileUnreachable

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileUnreachable
    target = DomicileTarget()