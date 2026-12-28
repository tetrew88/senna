"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessCreated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessCreated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessCreated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessCreated
    target = SennaProcessTarget()
