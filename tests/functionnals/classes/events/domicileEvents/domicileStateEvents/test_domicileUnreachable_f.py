"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileUnreachable import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileUnreachable_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileUnreachable

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileUnreachable
    target = DomicileTarget()