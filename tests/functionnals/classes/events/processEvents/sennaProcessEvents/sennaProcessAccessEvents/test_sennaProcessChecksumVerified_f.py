"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessChecksumVerified import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessChecksumVerified_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessChecksumVerified

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessChecksumVerified
    target = SennaProcessTarget()
