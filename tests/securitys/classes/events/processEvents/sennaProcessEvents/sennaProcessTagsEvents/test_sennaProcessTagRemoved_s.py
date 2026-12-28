"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagRemoved import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessTagRemoved_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessTagRemoved

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessTagRemoved
    target = SennaProcessTarget()
