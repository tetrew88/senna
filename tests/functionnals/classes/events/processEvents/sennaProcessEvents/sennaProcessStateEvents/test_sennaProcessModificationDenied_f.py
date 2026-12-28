"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessModificationDenied import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessModificationDenied_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessModificationDenied

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessModificationDenied
    target = SennaProcessTarget()
