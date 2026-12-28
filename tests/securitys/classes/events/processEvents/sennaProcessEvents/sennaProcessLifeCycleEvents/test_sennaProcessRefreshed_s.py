"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessRefreshed import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessRefreshed_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessRefreshed

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessRefreshed
    target = SennaProcessTarget()
