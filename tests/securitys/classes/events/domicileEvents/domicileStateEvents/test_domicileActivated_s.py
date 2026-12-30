"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileActivated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileActivated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileActivated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileActivated
    target = DomicileTarget()