"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessConformityChecked import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessConformityChecked_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessConformityChecked

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessConformityChecked
    target = SennaProcessTarget()
