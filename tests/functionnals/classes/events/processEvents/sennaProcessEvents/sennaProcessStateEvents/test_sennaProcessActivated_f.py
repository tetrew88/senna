"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStateEvents.sennaProcessActivated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessActivated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessActivated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessActivated
    target = SennaProcessTarget()
