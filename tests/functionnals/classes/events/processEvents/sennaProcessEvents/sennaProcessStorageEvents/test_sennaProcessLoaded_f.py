"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessStorageEvents.sennaProcessLoaded import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessLoaded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessLoaded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessLoaded
    target = SennaProcessTarget()
