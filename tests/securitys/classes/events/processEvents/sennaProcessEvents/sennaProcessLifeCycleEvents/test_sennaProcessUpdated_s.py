"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessUpdated
    target = SennaProcessTarget()
