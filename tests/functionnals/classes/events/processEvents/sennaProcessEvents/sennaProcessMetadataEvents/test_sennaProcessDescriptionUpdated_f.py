"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessMetadataEvents.sennaProcessDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessDescriptionUpdated
    target = SennaProcessTarget()
