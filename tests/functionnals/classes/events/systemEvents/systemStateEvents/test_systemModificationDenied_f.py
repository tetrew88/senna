"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemStateEvents.systemModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemModificationDenied
    target = SystemTarget()
