"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileActivated
    target = DomicileTarget()