"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessLifeCycleEvents.sennaProcessCreated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessCreated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessCreated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessCreated
    target = SennaProcessTarget()
