"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessSerializationEvents.sennaProcessSerialized import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessSerialized_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessSerialized

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessSerialized
    target = SennaProcessTarget()
