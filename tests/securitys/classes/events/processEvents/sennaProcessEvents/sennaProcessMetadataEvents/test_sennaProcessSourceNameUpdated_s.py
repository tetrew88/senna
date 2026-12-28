"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessSourceNameUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessSourceNameUpdated
    target = SennaProcessTarget()
