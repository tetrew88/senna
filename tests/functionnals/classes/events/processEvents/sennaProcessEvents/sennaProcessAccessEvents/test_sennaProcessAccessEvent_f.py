"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessAccessEvents.sennaProcessAccessEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessAccessEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessAccessEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessAccessEvent
    target = SennaProcessTarget()
