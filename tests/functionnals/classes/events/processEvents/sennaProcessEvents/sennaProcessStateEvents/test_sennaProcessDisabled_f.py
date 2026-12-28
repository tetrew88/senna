"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessDisabled import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessDisabled_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessDisabled

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessDisabled
    target = SennaProcessTarget()
