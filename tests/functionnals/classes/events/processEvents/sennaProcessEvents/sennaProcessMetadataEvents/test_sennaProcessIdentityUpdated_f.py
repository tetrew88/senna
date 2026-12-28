"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessIdentityUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessIdentityUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessIdentityUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessIdentityUpdated
    target = SennaProcessTarget()
