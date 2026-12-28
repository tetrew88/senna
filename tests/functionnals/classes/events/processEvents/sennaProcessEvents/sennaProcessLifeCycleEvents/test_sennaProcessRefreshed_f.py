"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessRefreshed import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessRefreshed_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessRefreshed

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessRefreshed
    target = SennaProcessTarget()
