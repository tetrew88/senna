"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileStateEvents.domicileModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileModificationDenied
    target = DomicileTarget()