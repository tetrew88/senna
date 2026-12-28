"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessSaved import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessSaved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessSaved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessSaved
    target = SennaProcessTarget()
