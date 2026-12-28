"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessUnregistered import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessUnregistered_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessUnregistered

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessUnregistered
    target = SennaProcessTarget()
