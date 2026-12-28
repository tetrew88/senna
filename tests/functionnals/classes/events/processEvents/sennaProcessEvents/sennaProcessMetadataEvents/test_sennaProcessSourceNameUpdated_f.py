"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessSourceNameUpdated
    target = SennaProcessTarget()
